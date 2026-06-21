#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBusinessCompetitionInfo(AlipayModel):
    clue_source: Optional[str] = None
    clue_total: Optional[str] = None
    manager_state: Optional[str] = None
    name: Optional[str] = None
    register_capital: Optional[str] = None
    register_date: Optional[str] = None
    relation: Optional[str] = None
    tyshxydm: Optional[str] = None
