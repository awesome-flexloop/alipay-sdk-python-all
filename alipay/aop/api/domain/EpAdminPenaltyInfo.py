#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpAdminPenaltyPartiesInfo import EpAdminPenaltyPartiesInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpAdminPenaltyInfo(AlipayModel):
    case_name: Optional[str] = None
    incident_date: Optional[str] = None
    issue_date: Optional[str] = None
    parties: Optional[List[EpAdminPenaltyPartiesInfo]] = None
    punish_cause: Optional[str] = None
    punish_date: Optional[str] = None
    punish_decision: Optional[str] = None
    punish_decision_no: Optional[str] = None
    punish_details: Optional[str] = None
    punish_gist: Optional[str] = None
    punish_organ: Optional[str] = None
    source: Optional[str] = None
    title: Optional[str] = None
