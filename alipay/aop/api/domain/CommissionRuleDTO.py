#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CommissionRelationDTO import CommissionRelationDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommissionRuleDTO(AlipayModel):
    charged_account_login_id: Optional[str] = None
    charged_account_name: Optional[str] = None
    commission_ratio: Optional[str] = None
    commission_relation_info_list: Optional[List[CommissionRelationDTO]] = None
    commission_relation_list: Optional[CommissionRelationDTO] = None
    create_time: Optional[str] = None
    end_date: Optional[str] = None
    rule_id: Optional[str] = None
    start_date: Optional[str] = None
