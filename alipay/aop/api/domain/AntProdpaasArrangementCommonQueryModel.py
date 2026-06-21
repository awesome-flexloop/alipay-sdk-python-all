#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ArrangementBaseSelector import ArrangementBaseSelector
from alipay.aop.api.domain.ArrangementConditionGroupSelector import ArrangementConditionGroupSelector
from alipay.aop.api.domain.ArrangementInvolvedPartyQuerier import ArrangementInvolvedPartyQuerier
from alipay.aop.api.domain.ArrangementNoQuerier import ArrangementNoQuerier
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasArrangementCommonQueryModel(AlipayModel):
    arrangement_base_selector: Optional[ArrangementBaseSelector] = None
    arrangement_condition_group_selector: Optional[ArrangementConditionGroupSelector] = None
    arrangement_involved_party_querier: Optional[ArrangementInvolvedPartyQuerier] = None
    arrangement_no_querier: Optional[ArrangementNoQuerier] = None
