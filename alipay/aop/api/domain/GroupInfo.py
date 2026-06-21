#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupInfo(AlipayModel):
    creator_uid: Optional[str] = None
    gmt_create: Optional[str] = None
    group_id: Optional[str] = None
    group_img: Optional[str] = None
    group_name: Optional[str] = None
    group_threshold: Optional[str] = None
    group_type: Optional[str] = None
    master_uid: Optional[str] = None
