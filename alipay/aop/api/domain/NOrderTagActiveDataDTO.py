#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NOrderTagActiveDataDTO(AlipayModel):
    coil_no: Optional[str] = None
    tag_id: Optional[str] = None
    touch_cnt: Optional[str] = None
    touch_user_cnt: Optional[str] = None
