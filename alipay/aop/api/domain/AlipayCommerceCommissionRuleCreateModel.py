#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommissionRuleCreateModel(AlipayModel):
    ant_shop_id: Optional[str] = None
    charged_account_login_id: Optional[str] = None
    charged_account_name: Optional[str] = None
    commission_ratio: Optional[str] = None
    end_date: Optional[str] = None
    start_date: Optional[str] = None
