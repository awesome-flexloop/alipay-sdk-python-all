#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInstitutionExportQueryModel(AlipayModel):
    aggr_day: Optional[str] = None
    end_date: Optional[str] = None
    scc: Optional[str] = None
    start_date: Optional[str] = None
