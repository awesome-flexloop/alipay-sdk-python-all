#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsCompetitionCompetitorSyncModel(AlipayModel):
    cn_name: Optional[str] = None
    code: Optional[str] = None
    competition_code: Optional[str] = None
    data_version: Optional[str] = None
    en_name: Optional[str] = None
    icon: Optional[str] = None
    status: Optional[str] = None
