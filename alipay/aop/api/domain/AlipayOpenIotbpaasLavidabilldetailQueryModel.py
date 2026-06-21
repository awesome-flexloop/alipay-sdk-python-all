#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotbpaasLavidabilldetailQueryModel(AlipayModel):
    gmt_recv_pay: Optional[str] = None
    rp_record_id: Optional[str] = None
    rp_record_type: Optional[str] = None
