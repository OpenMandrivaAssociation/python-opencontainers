Name:		python-opencontainers
Version:	0.0.14
Release:	1
Summary:	Python module for OCI specifications
License:	MPL-2.0
Group:		Development/Python
URL:		https://github.com/vsoch/oci-python
Source0:	opencontainers-0.0.14.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
Requires:	python%{pyver}dist(requests)

%description
Python module for OCI specifications.

%prep
%setup -q -n opencontainers-0.0.14
# pytest-runner is only there so setup.py test can run. ABF has no network.
sed -i '/setup_requires=\["pytest-runner"\]/d' setup.py

%install -a
rm -rf %{buildroot}%{python_sitelib}/opencontainers/tests

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{python_sitelib}/opencontainers
%{python_sitelib}/opencontainers-%{version}-py%{pyver}.egg-info
