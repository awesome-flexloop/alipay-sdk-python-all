#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtCrowdappEntityMatchModel(AlipayModel):
    check_crowd_app_permission: Optional[str] = None
    check_row_permission: Optional[str] = None
    crowd_app_ids: Optional[str] = None
    entity_id: Optional[str] = None
    operator: Optional[str] = None
