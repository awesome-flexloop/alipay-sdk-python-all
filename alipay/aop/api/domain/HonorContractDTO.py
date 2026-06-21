#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorContractDTO(AlipayModel):
    contract_content: Optional[str] = None
    contract_id: Optional[str] = None
    contract_name: Optional[str] = None
    default_checked: Optional[str] = None
    force_read: Optional[str] = None
    read_all: Optional[str] = None
    read_time: Optional[str] = None
    text_type: Optional[str] = None
