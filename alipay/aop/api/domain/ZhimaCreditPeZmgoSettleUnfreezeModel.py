#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UnfreezeExtendParams import UnfreezeExtendParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoSettleUnfreezeModel(AlipayModel):
    agreement_id: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    biz_time: Optional[str] = None
    order_title: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    unfreeze_amount: Optional[str] = None
    unfreeze_extend_params: Optional[UnfreezeExtendParams] = None
