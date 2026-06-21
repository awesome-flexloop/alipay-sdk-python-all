#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchSessionDetailModifyModel(AlipayModel):
    identity_id: Optional[str] = None
    new_title: Optional[str] = None
    operate_type: Optional[str] = None
    session_id: Optional[str] = None
