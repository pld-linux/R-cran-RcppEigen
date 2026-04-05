%define		fversion	%(echo %{version} |tr r -)
%define		modulename	RcppEigen
Summary:	Rcpp Integration for the Eigen Templated Linear Algebra Library
Name:		R-cran-%{modulename}
Version:	0.3.4.0.2
Release:	1
License:	GPL v2+
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	d636083ce19deae8f32883170314f2ea
URL:		https://cran.r-project.org/web/packages/RcppEigen/index.html
BuildRequires:	R >= 3.6.0
BuildRequires:	R-cran-Rcpp >= 0.11.0
BuildRequires:	libstdc++-devel
Requires(post,postun):	R >= 3.6.0
Requires(post,postun):	perl-base
Requires(post,postun):	textutils
Requires:	R >= 3.6.0
Requires:	R-cran-Rcpp >= 0.11.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
R and Eigen integration using Rcpp. Eigen is a C++ template library
for linear algebra: matrices, vectors, numerical solvers and related
algorithms. It supports dense and sparse matrices on integer, floating
point and complex numbers, decompositions of such matrices, and
solutions of linear systems.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library/
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library/

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/{DESCRIPTION,ChangeLog}
%{_libdir}/R/library/%{modulename}
