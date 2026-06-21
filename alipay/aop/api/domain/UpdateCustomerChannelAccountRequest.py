#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCustomerChannelAccountRequest(AlipayModel):
    binding_status: Optional[str] = None
    delete_flag: Optional[str] = None
    id: Optional[str] = None
    operator: Optional[str] = None
