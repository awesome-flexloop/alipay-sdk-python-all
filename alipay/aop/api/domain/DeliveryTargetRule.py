#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeliveryAvailableScope import DeliveryAvailableScope
from alipay.aop.api.domain.DeliveryCityCodeRule import DeliveryCityCodeRule
from alipay.aop.api.domain.DeliveryCrowdRule import DeliveryCrowdRule
from alipay.aop.api.domain.DeliveryMerchantInfo import DeliveryMerchantInfo
from alipay.aop.api.domain.DeliveryMerchantRule import DeliveryMerchantRule
from alipay.aop.api.domain.DeliverySearchBoxRule import DeliverySearchBoxRule
from alipay.aop.api.domain.DeliveryTemplateRule import DeliveryTemplateRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliveryTargetRule(AlipayModel):
    brand_id_list: Optional[str] = None
    delivery_available_scope: Optional[DeliveryAvailableScope] = None
    delivery_city_code_rule: Optional[DeliveryCityCodeRule] = None
    delivery_crowd_rule: Optional[DeliveryCrowdRule] = None
    delivery_merchant_infos: Optional[List[DeliveryMerchantInfo]] = None
    delivery_merchant_mode: Optional[str] = None
    delivery_merchant_rule: Optional[DeliveryMerchantRule] = None
    delivery_promo_tags: Optional[str] = None
    delivery_recall_mode: Optional[str] = None
    delivery_search_box_rule: Optional[DeliverySearchBoxRule] = None
    delivery_template_rule: Optional[DeliveryTemplateRule] = None
    delivery_type: Optional[str] = None
