#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StandardBailDTO(AlipayModel):
    amount: Optional[str] = None
    bail_status: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    migrate_to: Optional[str] = None
    open_id: Optional[str] = None
    partner_open_id: Optional[str] = None
    partner_user_id: Optional[str] = None
    scene_desc: Optional[str] = None
    type_code: Optional[str] = None
    user_id: Optional[str] = None
