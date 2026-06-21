#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupPurchaseBankCard import GroupPurchaseBankCard
from alipay.aop.api.domain.GroupPurchaseBusinessTime import GroupPurchaseBusinessTime
from alipay.aop.api.domain.GroupPurchaseCertificateInfo import GroupPurchaseCertificateInfo
from alipay.aop.api.domain.GroupPurchaseProofInfo import GroupPurchaseProofInfo
from alipay.aop.api.domain.GroupPurchaseSettleInfo import GroupPurchaseSettleInfo
from alipay.aop.api.domain.GroupPurchaseShopContactWayInfo import GroupPurchaseShopContactWayInfo
from alipay.aop.api.domain.GroupPurchaseShopLicenseInfo import GroupPurchaseShopLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupPurchaseShopModel(AlipayModel):
    address: Optional[str] = None
    bank_cards: Optional[List[GroupPurchaseBankCard]] = None
    business_time: Optional[List[GroupPurchaseBusinessTime]] = None
    contact_ways: Optional[List[GroupPurchaseShopContactWayInfo]] = None
    digital_poi_id: Optional[str] = None
    external_no: Optional[str] = None
    latitude: Optional[str] = None
    legal_info: Optional[GroupPurchaseCertificateInfo] = None
    license_info: Optional[GroupPurchaseShopLicenseInfo] = None
    longitude: Optional[str] = None
    mcc_l_1: Optional[str] = None
    mcc_l_2: Optional[str] = None
    name: Optional[str] = None
    out_door_image: Optional[str] = None
    proof_info: Optional[GroupPurchaseProofInfo] = None
    settle_infos: Optional[List[GroupPurchaseSettleInfo]] = None
