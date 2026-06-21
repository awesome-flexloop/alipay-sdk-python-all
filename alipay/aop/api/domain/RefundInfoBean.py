#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundInfoBean(AlipayModel):
    actual_ref_amt: Optional[str] = None
    mer_name: Optional[str] = None
    ord_amt: Optional[str] = None
    org_req_seq_id: Optional[str] = None
    req_seq_id: Optional[str] = None
    thirdpay_mer_id: Optional[str] = None
    thirdpay_org: Optional[str] = None
    trans_finish_time: Optional[str] = None
    trans_time: Optional[str] = None
