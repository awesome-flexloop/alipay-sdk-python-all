#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasFundInstitutionschoolinfCreateModel(AlipayModel):
    attr_code: Optional[str] = None
    bussess_adr: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    country_code: Optional[str] = None
    cust_type: Optional[str] = None
    declare_type: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    economy_type_code: Optional[str] = None
    ext_info: Optional[str] = None
    investment_country_code_one: Optional[str] = None
    is_special_economic_zone: Optional[str] = None
    isv_name: Optional[str] = None
    isv_phone: Optional[str] = None
    isv_request_no: Optional[str] = None
    link_man_name: Optional[str] = None
    link_phone: Optional[str] = None
    office_adr_en: Optional[str] = None
    org_name_en: Optional[str] = None
    org_type: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    remark_info: Optional[str] = None
    school_address: Optional[str] = None
    school_country: Optional[str] = None
    school_en_name: Optional[str] = None
    school_icon: Optional[str] = None
    school_icon_type: Optional[str] = None
    school_mcc: Optional[str] = None
    school_name: Optional[str] = None
    school_pid: Optional[str] = None
    school_stdcode: Optional[str] = None
    school_type: Optional[str] = None
    school_zipcode: Optional[str] = None
    special_economic_zone_company_type: Optional[str] = None
    trans_email: Optional[str] = None
