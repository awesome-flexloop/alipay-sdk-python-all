#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContractAttach import ContractAttach
from alipay.aop.api.domain.ContractPeople import ContractPeople
from alipay.aop.api.domain.Partner import Partner
from alipay.aop.api.domain.SealDisplayRequest import SealDisplayRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdContractOnestepsignCreateModel(AlipayModel):
    amount: Optional[str] = None
    amount_type: Optional[str] = None
    ante_dated_voucher_id: Optional[str] = None
    apply_people: Optional[ContractPeople] = None
    approve_instant_id: Optional[str] = None
    auto_renew_period: Optional[str] = None
    business_id: Optional[str] = None
    business_line: Optional[str] = None
    comment: Optional[str] = None
    contract_attaches: Optional[List[ContractAttach]] = None
    contract_code: Optional[str] = None
    contract_doc: Optional[ContractAttach] = None
    contract_duration: Optional[str] = None
    contract_name: Optional[str] = None
    contract_sign_type: Optional[str] = None
    currency: Optional[str] = None
    delivery_type: Optional[str] = None
    duration_unit: Optional[str] = None
    effect_time: Optional[str] = None
    effect_type: Optional[str] = None
    expire_time: Optional[str] = None
    ext: Optional[str] = None
    fifth_contract_type: Optional[str] = None
    first_contract_type: Optional[str] = None
    fourth_contract_type: Optional[str] = None
    give_back_type: Optional[str] = None
    in_charge_people: Optional[List[ContractPeople]] = None
    in_effect_type: Optional[str] = None
    invoice_target: Optional[str] = None
    invoice_type: Optional[str] = None
    legal_people: Optional[List[ContractPeople]] = None
    number: Optional[str] = None
    part_a: Optional[List[Partner]] = None
    part_b: Optional[List[Partner]] = None
    payer: Optional[str] = None
    phy_seal_type: Optional[str] = None
    remarks_on_printing: Optional[str] = None
    seal_order: Optional[str] = None
    second_contract_type: Optional[str] = None
    sign_params: Optional[List[SealDisplayRequest]] = None
    sixth_contract_type: Optional[str] = None
    source_system_id: Optional[str] = None
    tax_rate: Optional[str] = None
    tenant: Optional[str] = None
    third_contract_type: Optional[str] = None
    type: Optional[str] = None
