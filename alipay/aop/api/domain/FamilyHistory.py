#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FamilyHistory(AlipayModel):
    disease_name: Optional[str] = None
    family_relationship: Optional[str] = None
