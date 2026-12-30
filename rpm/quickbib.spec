%undefine _disable_source_fetch
%global doi2bib3_version 1.8.5

Name:           quickbib
Version:        1.0.0
Release:        1%{?dist}
Summary:        Quickly generate BibTeX entries from DOIs and arXiv IDs

License:        GPL-3.0-only
URL:            https://github.com/archisman-panigrahi/QuickBib
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/quickbib-%{version}.tar.gz
# doi2bib3 is only published on PyPI, so build it here as a subpackage that
# provides the python3-doi2bib3 runtime dependency required by QuickBib.
Source1:        https://files.pythonhosted.org/packages/d3/30/e60695410903e5cb99d8d4bb6d605ed4abea48b3b0d11ccee265a1e05acb/doi2bib3-1.8.5.tar.gz

BuildArch:      noarch
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  python3-devel

Requires:       python3-doi2bib3 >= %{doi2bib3_version}
Requires:       python3-pyqt6

%description
QuickBib is a small desktop utility that fetches bibliographic metadata for
DOIs, arXiv IDs, journal URLs and article titles and produces ready-to-use
BibTeX entries.

%package -n python3-doi2bib3
Summary:        Fetch BibTeX metadata for DOIs, arXiv IDs and journal URLs
License:        GPL-3.0-only
BuildArch:      noarch
Requires:       python3-requests
Requires:       python3-bibtexparser
# Subpackages inherit the main package's version, so advertise the real
# doi2bib3 version explicitly to satisfy quickbib's >= 1.8.1 requirement.
Provides:       python3-doi2bib3 = %{doi2bib3_version}

%description -n python3-doi2bib3
doi2bib3 resolves DOIs, arXiv identifiers, publisher URLs and article titles
and returns normalized BibTeX entries. It is the backend used by QuickBib.

%prep
%setup -q -n QuickBib-%{version}
%setup -q -T -D -b 1 -n doi2bib3-%{doi2bib3_version}

%build
cd %{_builddir}/QuickBib-%{version}
%meson
%meson_build

%install
cd %{_builddir}/QuickBib-%{version}
%meson_install
install -D -m 0644 LICENSE %{buildroot}%{_licensedir}/quickbib/LICENSE

# Install the PyPI source of doi2bib3 as a regular Python module.
cd %{_builddir}/doi2bib3-%{doi2bib3_version}
install -d %{buildroot}%{python3_sitelib}/doi2bib3
install -m 0644 doi2bib3/*.py %{buildroot}%{python3_sitelib}/doi2bib3/
install -m 0644 doi2bib3/*.json %{buildroot}%{python3_sitelib}/doi2bib3/
install -D -m 0755 scripts/doi2bib3 %{buildroot}%{_bindir}/doi2bib3
install -D -m 0644 LICENSE %{buildroot}%{_licensedir}/python3-doi2bib3/LICENSE

# Minimal metadata so importlib.metadata.version("doi2bib3") works.
install -d %{buildroot}%{python3_sitelib}/doi2bib3-%{doi2bib3_version}.dist-info
cat > %{buildroot}%{python3_sitelib}/doi2bib3-%{doi2bib3_version}.dist-info/METADATA <<EOF
Metadata-Version: 2.1
Name: doi2bib3
Version: %{doi2bib3_version}
Summary: Fetch BibTeX from DOI, arXiv ID, journal URL and article title
License: GPL-3.0-only
EOF
touch %{buildroot}%{python3_sitelib}/doi2bib3-%{doi2bib3_version}.dist-info/INSTALLER

%files
%license %{_licensedir}/quickbib/LICENSE
%{_bindir}/quickbib
%{_datadir}/applications/io.github.archisman_panigrahi.QuickBib.desktop
%{_datadir}/metainfo/io.github.archisman_panigrahi.QuickBib.metainfo.xml
%{_datadir}/icons/hicolor/128x128/apps/io.github.archisman_panigrahi.QuickBib.png
%{_datadir}/icons/hicolor/scalable/apps/io.github.archisman_panigrahi.QuickBib.svg
%{_datadir}/doc/quickbib/README.md
%{_datadir}/quickbib/

%files -n python3-doi2bib3
%license %{_licensedir}/python3-doi2bib3/LICENSE
%{_bindir}/doi2bib3
%{python3_sitelib}/doi2bib3/
%{python3_sitelib}/doi2bib3-%{doi2bib3_version}.dist-info/

%changelog
* Wed Nov 25 2026 Archisman Panigrahi <apandada1@gmail.com> - 0.9.9-1
- Initial RPM packaging, including the PyPI dependency python3-doi2bib3.
