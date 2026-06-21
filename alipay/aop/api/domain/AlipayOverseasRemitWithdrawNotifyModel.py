#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasRemitWithdrawNotifyModel(AlipayModel):
    participant_id: Optional[str] = None
    pass_through_info: Optional[str] = None
    withdraw_amount_currency: Optional[str] = None
    withdraw_amount_value: Optional[str] = None
    withdraw_id: Optional[str] = None
    withdraw_request_id: Optional[str] = None
    withdraw_result_code: Optional[str] = None
    withdraw_result_message: Optional[str] = None
    withdraw_result_status: Optional[str] = None
    withdraw_time: Optional[str] = None
