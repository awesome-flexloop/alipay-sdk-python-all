#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantSettleRelationProcessorRequest import MerchantSettleRelationProcessorRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIndirectmerchantCreateModel(AlipayModel):
    industry_template_code: Optional[str] = None
    login_id: Optional[str] = None
    logo_image_id: Optional[str] = None
    logo_url: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_settle_relation_list: Optional[List[MerchantSettleRelationProcessorRequest]] = None
    phone: Optional[str] = None
    smid: Optional[str] = None
