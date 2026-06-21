#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsCheerResultConfirmModel(AlipayModel):
    game_serial_number: Optional[str] = None
    is_success: Optional[str] = None
    other_team_score: Optional[str] = None
    user_team_score: Optional[str] = None
