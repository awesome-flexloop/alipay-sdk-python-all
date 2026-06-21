#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsMarketingGiftSendModel(AlipayModel):
    channel: Optional[str] = None
    entrance: Optional[str] = None
    gain_now: Optional[str] = None
    gift_prod_code: Optional[str] = None
    insured_open_id: Optional[str] = None
    insured_user_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    relation_to_apply: Optional[str] = None
    right_no_list: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
