#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndividualInfo(AlipayModel):
    date_of_birth: Optional[str] = None
    id_number: Optional[str] = None
    name: Optional[str] = None
    nationality: Optional[str] = None
    residential_address: Optional[str] = None
    type: Optional[str] = None
