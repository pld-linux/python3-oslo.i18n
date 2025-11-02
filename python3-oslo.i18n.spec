#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_with	tests	# unit tests (incomplete dependencies)

Summary:	Oslo i18n library
Summary(pl.UTF-8):	Biblioteka Oslo i18n
Name:		python3-oslo.i18n
Version:	6.6.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/oslo-i18n/
Source0:	https://files.pythonhosted.org/packages/source/o/oslo.i18n/oslo_i18n-%{version}.tar.gz
# Source0-md5:	b047b6323cc46733aa5e230d8a94b3c2
URL:		https://pypi.org/project/oslo.i18n
BuildRequires:	python3-pbr >= 6.1.1
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-babel >= 2.5.0
BuildRequires:	python3-oslo.config >= 5.2.0
BuildRequires:	python3-oslotest >= 3.2.0
BuildRequires:	python3-stestr >= 2.0.0
BuildRequires:	python3-testscenarios >= 0.4
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	python3-openstackdocstheme >= 2.2.1
BuildRequires:	python3-reno >= 3.1.0
BuildRequires:	python3-sphinxcontrib-apidoc >= 0.2.0
BuildRequires:	sphinx-pdg-3 >= 2.0.0
%endif
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The oslo.i18n library contain utilities for working with
internationalization (i18n) features, especially translation for text
strings in an application or library.

%description -l pl.UTF-8
Biblioteka oslo.i18n zawiera narzędzia do pracy z funkcjonalnością
umiędzynarodowienia (internationalization - i18n), w szczególności
tłumaczenia łańcuchów tekstowych w aplikachach lub bibliotekach.

%package apidocs
Summary:	API documentation for Python oslo.i18n module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona oslo.i18n
Group:		Documentation

%description apidocs
API documentation for Pythona oslo.i18n module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona oslo.i18n.

%prep
%setup -q -n oslo_i18n-%{version}

%build
%py3_build

%if %{with tests}
stestr run
%endif

%if %{with doc}
sphinx-build-3 -b html doc/source doc/build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/oslo_i18n/tests

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README.rst
%{py3_sitescriptdir}/oslo_i18n
%{py3_sitescriptdir}/oslo.i18n-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/build/html/{_static,contributor,reference,user,*.html,*.js}
%endif
