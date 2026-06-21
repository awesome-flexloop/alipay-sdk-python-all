#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMembertaskProcessSyncModel(AlipayModel):
    biz_param: Optional[str] = None
    biz_type: Optional[str] = None
    money: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
