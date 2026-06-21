#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BrandChainBankCardInfo import BrandChainBankCardInfo
from alipay.aop.api.domain.BrandChainContactInfo import BrandChainContactInfo
from alipay.aop.api.domain.BrandChainShopInfo import BrandChainShopInfo
from alipay.aop.api.domain.BusinessLicenseInfo import BusinessLicenseInfo
from alipay.aop.api.domain.SpecialLicenseInfo import SpecialLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopBrandchainCreateModel(AlipayModel):
    bank_card_info: Optional[BrandChainBankCardInfo] = None
    brand_app_id: Optional[str] = None
    business_license_info: Optional[BusinessLicenseInfo] = None
    contact_info: Optional[BrandChainContactInfo] = None
    face_to_face_rate: Optional[str] = None
    inteop_order_no: Optional[str] = None
    jsapi_pay_rate: Optional[str] = None
    mcc_code: Optional[str] = None
    shop_info: Optional[BrandChainShopInfo] = None
    special_license_info: Optional[SpecialLicenseInfo] = None
