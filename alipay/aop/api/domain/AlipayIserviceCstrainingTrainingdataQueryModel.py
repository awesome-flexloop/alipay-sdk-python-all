#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCstrainingTrainingdataQueryModel(AlipayModel):
    end_time: Optional[str] = None
    member_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    path_id: Optional[str] = None
    path_name: Optional[str] = None
    playscript_id: Optional[str] = None
    playscript_name: Optional[str] = None
    start_time: Optional[str] = None
    tenant_id: Optional[str] = None
    type: Optional[str] = None
    user_name: Optional[str] = None
