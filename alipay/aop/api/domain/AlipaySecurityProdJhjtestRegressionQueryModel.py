#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DomainNestOther import DomainNestOther
from alipay.aop.api.domain.PubNestPub import PubNestPub
from alipay.aop.api.domain.RegressionInDomian import RegressionInDomian
from alipay.aop.api.domain.RegressionPublic import RegressionPublic
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdJhjtestRegressionQueryModel(AlipayModel):
    a_test_a: Optional[str] = None
    boolean_a: Optional[str] = None
    date_a: Optional[str] = None
    domain_nest: Optional[DomainNestOther] = None
    nest_pubic: Optional[PubNestPub] = None
    number_a: Optional[str] = None
    only_domin: Optional[RegressionInDomian] = None
    only_pub: Optional[RegressionPublic] = None
    only_public: Optional[RegressionPublic] = None
    path_para: Optional[str] = None
    price_a: Optional[str] = None
    query_para: Optional[str] = None
    string: Optional[str] = None
    string_open_id: Optional[str] = None
