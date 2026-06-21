#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShiftBaseInfo(AlipayModel):
    code: Optional[str] = None
    nebula_user_id: Optional[str] = None
    pb_end_time: Optional[str] = None
    pb_start_time: Optional[str] = None
    shift_type: Optional[str] = None
    skill_group_id_list: Optional[str] = None
    tnt_inst_id: Optional[str] = None
