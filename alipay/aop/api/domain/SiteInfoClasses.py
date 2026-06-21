#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpIndustryModelClasses import EpIndustryModelClasses
from alipay.aop.api.domain.EpStockInfoClasses import EpStockInfoClasses
from alipay.aop.api.domain.FileInfoClasses import FileInfoClasses
from alipay.aop.api.domain.ZmEpRegistrationPlaceInfoClasses import ZmEpRegistrationPlaceInfoClasses
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteInfoClasses(AlipayModel):
    address: Optional[str] = None
    approval_date: Optional[str] = None
    build_date: Optional[str] = None
    business_period_from: Optional[str] = None
    business_period_to: Optional[str] = None
    cancellation_date: Optional[str] = None
    chief_representative: Optional[str] = None
    email: Optional[str] = None
    enterprise_name: Optional[str] = None
    executing_partner: Optional[str] = None
    executive_partner: Optional[str] = None
    frdb: Optional[str] = None
    grade_a_taxpayer_evaluation_year: Optional[str] = None
    incoming_gov_office: Optional[str] = None
    industry_model: Optional[EpIndustryModelClasses] = None
    investors: Optional[str] = None
    legal_representative: Optional[str] = None
    legal_representative_or_pe: Optional[str] = None
    modified_time: Optional[str] = None
    old_name: Optional[str] = None
    operating_address: Optional[str] = None
    operating_scope: Optional[str] = None
    operator: Optional[str] = None
    phone: Optional[str] = None
    principal: Optional[str] = None
    province_or_city: Optional[str] = None
    registe_organ: Optional[str] = None
    register_status: Optional[str] = None
    registr_id: Optional[str] = None
    registration_capital: Optional[str] = None
    registration_place: Optional[ZmEpRegistrationPlaceInfoClasses] = None
    representative_of_partner: Optional[str] = None
    revocation_date: Optional[str] = None
    sanitized_name: Optional[str] = None
    sent_company_name: Optional[str] = None
    shanghai_shenzhen_stock_list: Optional[List[EpStockInfoClasses]] = None
    site_info_abbreviation: Optional[str] = None
    site_info_business_location: Optional[str] = None
    site_info_enterprise_cert_file_list: Optional[List[FileInfoClasses]] = None
    site_info_id: Optional[str] = None
    site_info_name: Optional[str] = None
    site_info_title: Optional[str] = None
    standardized_name: Optional[str] = None
    type: Optional[str] = None
    type_code: Optional[str] = None
    tyshxydm: Optional[str] = None
    zczbbz: Optional[str] = None
