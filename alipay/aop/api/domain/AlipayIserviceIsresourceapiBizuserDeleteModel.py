#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsresourceapiBizuserDeleteModel(AlipayModel):
    biz_user_id: Optional[str] = None
    leave_type: Optional[str] = None
    reason: Optional[str] = None
    tnt_inst_id: Optional[str] = None
