#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourOrderSyncResponse(AlipayModel):
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_voucher_id: Optional[str] = None
    user_id: Optional[str] = None
    vid: Optional[str] = None
    voucher_user_ids: Optional[str] = None
    vourcher_user_ids: Optional[str] = None
