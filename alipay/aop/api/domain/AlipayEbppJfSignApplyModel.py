#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppJfSignApplyModel(AlipayModel):
    billkey: Optional[str] = None
    biz_type: Optional[str] = None
    cert_no: Optional[str] = None
    channel: Optional[str] = None
    inst_code: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    service_code: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
