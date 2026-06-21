#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizeInfo(AlipayModel):
    auth_ids: Optional[str] = None
    auth_materials: Optional[str] = None
    auth_name: Optional[str] = None
    end_date: Optional[str] = None
    start_date: Optional[str] = None
