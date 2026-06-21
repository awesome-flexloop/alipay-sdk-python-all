#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShareCodeCreateExtendParam import ShareCodeCreateExtendParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectSharetokenCreateModel(AlipayModel):
    biz_link: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_tracker: Optional[str] = None
    channel_info: Optional[str] = None
    expire_time: Optional[str] = None
    extend_params: Optional[ShareCodeCreateExtendParam] = None
    merchant_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_open_id: Optional[str] = None
    partner_id: Optional[str] = None
    pay_amount: Optional[str] = None
    sub_merchant_id: Optional[str] = None
