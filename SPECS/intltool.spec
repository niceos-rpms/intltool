Name:           intltool
Version:        0.51.0
Release:        1%{?dist}
Summary:        Internationalization and localization tools for software
Summary(ru):    Инструменты для интернационализации и локализации программного обеспечения
License:        GPL-2.0-or-later
URL:            https://freedesktop.org/wiki/Software/intltool
Source0:        https://launchpad.net/intltool/+download/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФT GROUP") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

Requires:       perl-XML-Parser
BuildRequires:  perl-XML-Parser

Provides:       XML-Parser

%description
intltool is a set of scripts to extract and merge translatable strings from
source files for use with GNU gettext. It simplifies internationalization and
localization workflows and supports various file formats such as .desktop, .xml,
.ini and others.

%description -l ru
intltool — это набор утилит для извлечения и обработки переводимых строк из
исходных файлов, предназначенный для использования с GNU gettext. Он упрощает
процесс интернационализации и локализации программного обеспечения и
поддерживает различные форматы файлов, такие как .desktop, .xml, .ini и другие.

%prep
%setup -q -n %{name}-%{version}

%build
sed -i 's:\\\${:\\\$\\{:' intltool-update.in

%configure
%make_build

%install
%make_install
install -v -Dm 0644 doc/I18N-HOWTO %{buildroot}%{_docdir}/%{name}-%{version}/I18N-HOWTO

%check
make %{?_smp_mflags} check

%files
%defattr(-,root,root)
%{_docdir}/%{name}-%{version}/I18N-HOWTO
%{_bindir}/*
%{_datadir}/aclocal/intltool.m4
%{_datadir}/intltool/*
%{_mandir}/man8/*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 0.51.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
