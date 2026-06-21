#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BankCardInfo import BankCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectActivityCreateModel(AlipayModel):
    activity_type: Optional[str] = None
    alias_name: Optional[str] = None
    app_market: Optional[str] = None
    app_name: Optional[str] = None
    app_screenshot: Optional[str] = None
    app_status: Optional[str] = None
    auth_license: Optional[str] = None
    bank_account: Optional[BankCardInfo] = None
    bank_account_prove: Optional[str] = None
    bank_cooperation_agreement: Optional[str] = None
    business_license_pic: Optional[str] = None
    certificate_file: Optional[str] = None
    charge_sample: Optional[str] = None
    checkstand_pic: Optional[str] = None
    diplomatic_note: Optional[str] = None
    icp_license: Optional[str] = None
    indoor_pic: Optional[str] = None
    industry_code: Optional[str] = None
    industry_qualification_image: Optional[str] = None
    institutional_organization_pic: Optional[str] = None
    legal_person_license_auth_pic: Optional[str] = None
    legal_person_pic: Optional[str] = None
    legal_person_registration_pic: Optional[str] = None
    medical_instrument_practice_license_pic: Optional[str] = None
    name: Optional[str] = None
    org_cert_pic: Optional[str] = None
    pc_site: Optional[str] = None
    pc_site_status: Optional[str] = None
    private_nonenterprise_units: Optional[str] = None
    quota_per_day: Optional[str] = None
    quota_per_each: Optional[str] = None
    run_school_license_pic: Optional[str] = None
    settled_pic: Optional[str] = None
    shop_entrance_pic: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    withhold_service_desc: Optional[str] = None
    withhold_service_name: Optional[str] = None
