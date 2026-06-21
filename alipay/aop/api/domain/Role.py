#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Role(AlipayModel):
    ccs_instance_id: Optional[str] = None
    create_time: Optional[str] = None
    creator_id: Optional[str] = None
    description: Optional[str] = None
    function_ids: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    update_time: Optional[str] = None
    updater_id: Optional[str] = None
