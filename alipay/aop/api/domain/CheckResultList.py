#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CheckResultList(AlipayModel):
    action_id: Optional[str] = None
    action_name: Optional[str] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    ext_infos: Optional[str] = None
    success: Optional[str] = None
