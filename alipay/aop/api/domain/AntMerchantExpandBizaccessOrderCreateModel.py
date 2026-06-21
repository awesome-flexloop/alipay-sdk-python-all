#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CertificateInfoForEntry import CertificateInfoForEntry
from alipay.aop.api.domain.CommonMerchantLicenseInfo import CommonMerchantLicenseInfo
from alipay.aop.api.domain.IsvCommissionInfo import IsvCommissionInfo
from alipay.aop.api.domain.MerchantPriceRelatedInfo import MerchantPriceRelatedInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBizaccessOrderCreateModel(AlipayModel):
    benefit_info: Optional[CertificateInfoForEntry] = None
    external_id: Optional[str] = None
    isv_commission_info: Optional[List[IsvCommissionInfo]] = None
    legal_info: Optional[CertificateInfoForEntry] = None
    legal_person_logon_id: Optional[str] = None
    license_info: Optional[CommonMerchantLicenseInfo] = None
    mcc_code: Optional[str] = None
    merchant_logon_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_type: Optional[str] = None
    need_interface_auth: Optional[str] = None
    need_operation_auth: Optional[str] = None
    need_register_merchant: Optional[str] = None
    optional_front_prod_code: Optional[str] = None
    phone: Optional[str] = None
    price_infos: Optional[List[MerchantPriceRelatedInfo]] = None
    qualifications: Optional[List[CommonMerchantLicenseInfo]] = None
    scene_biz_code: Optional[str] = None
