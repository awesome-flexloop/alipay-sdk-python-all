#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VariablesOfProcessInstanceOpenMqDTO(AlipayModel):
    app_key: Optional[str] = None
    create_time: Optional[str] = None
    group_id: Optional[str] = None
    name: Optional[str] = None
    process_instance_id: Optional[str] = None
    update_time: Optional[str] = None
    value: Optional[str] = None
    variable_id: Optional[str] = None
