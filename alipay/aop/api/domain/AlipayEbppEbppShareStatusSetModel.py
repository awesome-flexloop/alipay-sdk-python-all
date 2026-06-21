#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppShareStatusSetModel(AlipayModel):
    open_id: Optional[str] = None
    out_process_id: Optional[str] = None
    process_id: Optional[str] = None
    share_open_id: Optional[str] = None
    share_uid: Optional[str] = None
    share_user_benefit_expire: Optional[str] = None
    share_user_benefit_start: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
