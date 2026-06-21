#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractOrderSendLogDTO(AlipayModel):
    files: Optional[str] = None
    log_id: Optional[str] = None
    remark: Optional[str] = None
    send_time: Optional[str] = None
    sender: Optional[str] = None
    status: Optional[str] = None
