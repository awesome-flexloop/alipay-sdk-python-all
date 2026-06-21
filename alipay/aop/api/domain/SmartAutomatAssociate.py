#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SmartAutomatAssociate(AlipayModel):
    associate_type: Optional[str] = None
    associate_user_id: Optional[str] = None
