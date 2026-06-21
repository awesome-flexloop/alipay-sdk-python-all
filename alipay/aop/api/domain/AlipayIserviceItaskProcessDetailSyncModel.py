#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtendFieldInfo import ExtendFieldInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskProcessDetailSyncModel(AlipayModel):
    app_name: Optional[str] = None
    exapp_name: Optional[str] = None
    exsystem_operator_id: Optional[str] = None
    exsystem_operator_name: Optional[str] = None
    exsystem_ticket_id: Optional[str] = None
    exsystem_ticket_state: Optional[str] = None
    extend_field_infos: Optional[List[ExtendFieldInfo]] = None
