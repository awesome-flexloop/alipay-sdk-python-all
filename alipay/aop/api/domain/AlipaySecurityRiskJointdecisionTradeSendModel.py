#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskJointdecisionTradeSendModel(AlipayModel):
    out_trade_no: Optional[str] = None
    payee_account: Optional[str] = None
    payee_account_open_id: Optional[str] = None
    pid: Optional[str] = None
    risk_custom_info: Optional[str] = None
    risk_trade_feedback: Optional[str] = None
    risk_trade_feedback_time: Optional[str] = None
    scene: Optional[str] = None
    smid: Optional[str] = None
    task_id: Optional[str] = None
    trade_no: Optional[str] = None
