#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherSendModel(AlipayModel):
    amount: Optional[str] = None
    extend_info: Optional[str] = None
    login_id: Optional[str] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    taobao_nick: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
