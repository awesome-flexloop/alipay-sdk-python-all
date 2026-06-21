#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContactInfomation import ContactInfomation
from alipay.aop.api.domain.MerchantInformation import MerchantInformation
from alipay.aop.api.domain.SalePlanInfo import SalePlanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdProtocolOrderPreviewModel(AlipayModel):
    card_nos: Optional[str] = None
    contact_info: Optional[ContactInfomation] = None
    include_custom_protocol: Optional[str] = None
    merchant_info: Optional[MerchantInformation] = None
    need_file: Optional[str] = None
    need_fill_item: Optional[str] = None
    need_html: Optional[str] = None
    sale_plans: Optional[SalePlanInfo] = None
    source: Optional[str] = None
