#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DtBankPreferenceDiscountRule import DtBankPreferenceDiscountRule
from alipay.aop.api.domain.DtBankPreferenceIntelligentRule import DtBankPreferenceIntelligentRule
from alipay.aop.api.domain.DtBankPreferenceMultiStagedRule import DtBankPreferenceMultiStagedRule
from alipay.aop.api.domain.DtBankPreferenceRandomRule import DtBankPreferenceRandomRule
from alipay.aop.api.domain.DtBankPreferenceSingleRule import DtBankPreferenceSingleRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtBankPreferenceTypeInfo(AlipayModel):
    discount_rule: Optional[DtBankPreferenceDiscountRule] = None
    intelligent_rule: Optional[DtBankPreferenceIntelligentRule] = None
    multi_staged_rule: Optional[DtBankPreferenceMultiStagedRule] = None
    preference_type: Optional[str] = None
    random_rule: Optional[DtBankPreferenceRandomRule] = None
    single_rule: Optional[DtBankPreferenceSingleRule] = None
    use_threshold: Optional[str] = None
