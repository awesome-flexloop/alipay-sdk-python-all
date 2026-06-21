#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReceiveInfoDto import ReceiveInfoDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoBillableInfoDto(AlipayModel):
    is_abroad: Optional[str] = None
    is_current_buyer: Optional[str] = None
    po_no: Optional[str] = None
    receive_info: Optional[ReceiveInfoDto] = None
