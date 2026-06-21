#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTransferPaymentNotifyModel(AlipayModel):
    pass_through_info: Optional[str] = None
    payer_agent_id: Optional[str] = None
    transfer_request_id: Optional[str] = None
