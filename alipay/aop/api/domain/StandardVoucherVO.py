#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardVoucherVO(AlipayModel):
    event_code: Optional[str] = None
    ext_info: Optional[str] = None
    fund_biz_code: Optional[str] = None
    fund_biz_name: Optional[str] = None
    id: Optional[str] = None
    idempotent_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    trans_direction: Optional[str] = None
    trans_inst_id: Optional[str] = None
    voucher_type: Optional[str] = None
