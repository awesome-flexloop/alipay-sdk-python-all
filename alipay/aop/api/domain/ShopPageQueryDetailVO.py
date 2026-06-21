#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.ComplexBusinessTime import ComplexBusinessTime
from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.domain.IndustryQualificationInfo import IndustryQualificationInfo
from alipay.aop.api.domain.MerchantShopIndustryInfo import MerchantShopIndustryInfo
from alipay.aop.api.domain.ShopBusinessTime import ShopBusinessTime
from alipay.aop.api.domain.ShopExtInfo import ShopExtInfo
from alipay.aop.api.domain.ShopIndustryLicense import ShopIndustryLicense
from alipay.aop.api.domain.ShopRecommendInfo import ShopRecommendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopPageQueryDetailVO(AlipayModel):
    alipay_poiid: Optional[str] = None
    brand_id: Optional[str] = None
    business_address: Optional[AddressInfo] = None
    business_time: Optional[List[ShopBusinessTime]] = None
    card_account_no: Optional[str] = None
    cert_image: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    contact_infos: Optional[List[ContactInfo]] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    ext_infos: Optional[List[ShopExtInfo]] = None
    industry_info: Optional[List[MerchantShopIndustryInfo]] = None
    industry_license: Optional[List[ShopIndustryLicense]] = None
    ip_role_id: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_name: Optional[str] = None
    license_auth_letter_image: Optional[str] = None
    memo: Optional[str] = None
    new_business_time: Optional[ComplexBusinessTime] = None
    new_shop_category: Optional[str] = None
    out_door_images: Optional[str] = None
    qualifications: Optional[List[IndustryQualificationInfo]] = None
    scene: Optional[str] = None
    settle_alipay_logon_id: Optional[str] = None
    shop_category: Optional[str] = None
    shop_id: Optional[str] = None
    shop_info_status: Optional[str] = None
    shop_main_type: Optional[str] = None
    shop_name: Optional[str] = None
    shop_recommend_info: Optional[ShopRecommendInfo] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
