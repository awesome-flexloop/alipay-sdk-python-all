#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BelongMerchantInfoDTO import BelongMerchantInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEnergyReceiveSendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    belong_merchant_info: Optional[BelongMerchantInfoDTO] = None
    get_time: Optional[str] = None
    goods_id: Optional[str] = None
    record_id: Optional[str] = None
    trade_no: Optional[str] = None
