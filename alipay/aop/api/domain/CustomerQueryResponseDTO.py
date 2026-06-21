#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomerQueryResponseDTO(AlipayModel):
    bid: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_name: Optional[str] = None
    owner_bd_name: Optional[str] = None
    owner_bd_work_no: Optional[str] = None
