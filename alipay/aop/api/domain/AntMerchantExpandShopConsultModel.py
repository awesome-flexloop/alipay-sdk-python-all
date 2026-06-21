#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.ContactInfo import ContactInfo
from alipay.aop.api.domain.IndustryQualificationInfo import IndustryQualificationInfo
from alipay.aop.api.domain.SettleCardInfo import SettleCardInfo
from alipay.aop.api.domain.ShopBusinessTime import ShopBusinessTime
from alipay.aop.api.domain.ShopExtInfo import ShopExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopConsultModel(AlipayModel):
    biz_cards: Optional[List[SettleCardInfo]] = None
    brand_id: Optional[str] = None
    business_address: Optional[AddressInfo] = None
    business_time: Optional[List[ShopBusinessTime]] = None
    cert_image: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    contact_infos: Optional[List[ContactInfo]] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    ext_infos: Optional[List[ShopExtInfo]] = None
    ip_role_id: Optional[str] = None
    legal_cert_no: Optional[str] = None
    legal_name: Optional[str] = None
    license_auth_letter_image: Optional[str] = None
    memo: Optional[str] = None
    out_door_images: Optional[str] = None
    qualifications: Optional[List[IndustryQualificationInfo]] = None
    scene: Optional[str] = None
    settle_alipay_logon_id: Optional[str] = None
    shop_category: Optional[str] = None
    shop_name: Optional[str] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
