#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdInfoDTO(AlipayModel):
    create_time: Optional[str] = None
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    crowd_name: Optional[str] = None
    crowd_num: Optional[str] = None
    effective_time: Optional[str] = None
    ext_crowd_key: Optional[str] = None
    id: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    update_time: Optional[str] = None
