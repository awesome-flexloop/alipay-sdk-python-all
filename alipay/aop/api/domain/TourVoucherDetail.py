#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourVoucherDetail(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    code_info: Optional[str] = None
    identity_name: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    out_vercher_id: Optional[str] = None
    out_voucher_id: Optional[str] = None
    scenic_id: Optional[str] = None
    source_num: Optional[str] = None
    status: Optional[str] = None
    tele_no: Optional[str] = None
    verify_method: Optional[str] = None
    verify_open_id: Optional[str] = None
    verify_user_id: Optional[str] = None
    voucher_info: Optional[str] = None
