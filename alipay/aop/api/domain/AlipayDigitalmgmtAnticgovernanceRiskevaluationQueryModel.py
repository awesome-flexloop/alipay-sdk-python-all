#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RiskEvaluationQueryRequest import RiskEvaluationQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtAnticgovernanceRiskevaluationQueryModel(AlipayModel):
    risk_evaluation_query_request: Optional[RiskEvaluationQueryRequest] = None
