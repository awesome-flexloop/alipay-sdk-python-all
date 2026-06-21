#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorIotnsphgHgauthGetModel(AlipayModel):
    amount: Optional[str] = None
    biz_tid: Optional[str] = None
    ori_out_trade_no: Optional[str] = None
    ori_req_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    pid: Optional[str] = None
    req_id: Optional[str] = None
    service_id: Optional[str] = None
    sn: Optional[str] = None
    terminal_id: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
