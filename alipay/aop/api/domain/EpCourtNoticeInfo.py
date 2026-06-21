#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpPartiesDetailsInfo import EpPartiesDetailsInfo
from alipay.aop.api.domain.EpSubordinateRegionalInfo import EpSubordinateRegionalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCourtNoticeInfo(AlipayModel):
    affiliating_area: Optional[EpSubordinateRegionalInfo] = None
    body: Optional[str] = None
    case_cause: Optional[str] = None
    case_no: Optional[str] = None
    court: Optional[str] = None
    court_date: Optional[str] = None
    issue_date: Optional[str] = None
    other_roles: Optional[str] = None
    parties_details: Optional[List[EpPartiesDetailsInfo]] = None
    titles: Optional[str] = None
