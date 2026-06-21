#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitResultFinishModel(AlipayModel):
    biz_result_code: Optional[str] = None
    biz_result_msg: Optional[str] = None
    biz_result_status: Optional[str] = None
    complete_time: Optional[str] = None
    external_biz_no: Optional[str] = None
    receiver_mid: Optional[str] = None
    sender_mid: Optional[str] = None
